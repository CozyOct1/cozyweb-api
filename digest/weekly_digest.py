#!/usr/bin/env python3
"""CozyWeb weekly digest publisher. Runs only from the dedicated systemd unit."""
import argparse
import json
import sqlite3
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

DB = Path('/opt/homelab/data/typecho/site/usr/typecho.db')
HISTORY = Path('/var/lib/cozyweb-api/history.jsonl')
ZONE = ZoneInfo('Asia/Shanghai')

def query_entries():
    sql = "SELECT COALESCE(json_agg(x), '[]'::json) FROM (SELECT title,url,feed FROM (SELECT e.title,e.url,f.title AS feed,e.starred,e.created_at,row_number() OVER (PARTITION BY e.feed_id ORDER BY e.starred DESC,e.created_at DESC) AS rn FROM entries e JOIN feeds f ON f.id=e.feed_id WHERE e.created_at >= now() - interval '7 days' AND e.status <> 'removed' AND f.site_url NOT LIKE '%cozyweb.cloud%') ranked WHERE rn <= 2 ORDER BY starred DESC,created_at DESC LIMIT 12) x"
    out = subprocess.run(['docker','exec','miniflux-db','psql','-U','miniflux','-d','miniflux','-At','-c',sql],capture_output=True,text=True,check=True,timeout=20).stdout.strip()
    return json.loads(out)

def metrics():
    cutoff = time.time() - 7*86400
    rows=[]
    if HISTORY.exists():
        for line in HISTORY.open():
            try:
                item=json.loads(line)
                stamp=item.get('generated_at') or item.get('timestamp')
                if stamp and datetime.fromisoformat(stamp.replace('Z','+00:00')).timestamp() >= cutoff:
                    rows.append(item)
            except (ValueError, KeyError, TypeError):
                pass
    return len(rows)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--preview',action='store_true')
    args=parser.parse_args()
    now=datetime.now(ZONE)
    week=now.isocalendar()
    slug=f'cozy-weekly-digest-{week.year}-w{week.week:02d}'
    title=f'cozy的服务器建设日记｜{week.year} 年第 {week.week} 周阅读与建设简报'
    entries=query_entries()
    if not entries:
        raise SystemExit('No recent RSS entries; refusing empty publication')
    lines=['<!--markdown-->','这是一份自动整理的每周简报。阅读条目来自 CozyWeb 的 RSS 订阅，建设记录来自已公开的博客文章。','', '## 本周阅读','']
    for entry in entries:
        name=str(entry['title']).replace('[','\\[').replace(']','\\]')[:120]
        url=str(entry['url'])
        if not url.startswith(('https://','http://')):
            continue
        lines.append(f'- [{name}]({url}) · {entry["feed"]}')
    lines.extend(['','## 本周建设',''])
    with sqlite3.connect(f'file:{DB}?mode=ro',uri=True) as con:
        posts=con.execute("SELECT title,cid FROM typecho_contents WHERE type='post' AND status='publish' AND created>=? AND slug<>? ORDER BY created DESC LIMIT 8",(int((now-timedelta(days=7)).timestamp()),slug)).fetchall()
        exists=con.execute('SELECT cid FROM typecho_contents WHERE slug=?',(slug,)).fetchone()
    for post_title,post_cid in posts:
        lines.append(f'- [{post_title}](https://cozyweb.cloud/index.php/archives/{post_cid}/)')
    if not posts:
        lines.append('本周没有新发布的建设日记。')
    lines.extend(['',f'过去七天状态 API 留存了 {metrics()} 条采样记录。','', '以上是自动汇总，原文以链接页面为准。'])
    body='\n'.join(lines)+'\n'
    if args.preview:
        print(json.dumps({'title':title,'slug':slug,'body':body},ensure_ascii=False,indent=2))
        return
    if exists:
        print(f'Already published: {slug}')
        return
    backup=DB.with_name(f'typecho-before-weekly-digest-{now:%Y%m%d-%H%M%S}.db')
    with sqlite3.connect(DB) as src, sqlite3.connect(backup) as dst:
        src.backup(dst)
    backup.chmod(0o600)
    with sqlite3.connect(DB,timeout=20) as con:
        con.execute('BEGIN IMMEDIATE')
        if con.execute('SELECT 1 FROM typecho_contents WHERE slug=?',(slug,)).fetchone():
            return
        cursor=con.execute('INSERT INTO typecho_contents (title,slug,created,modified,text,"order",authorId,template,type,status,password,commentsNum,allowComment,allowPing,allowFeed,parent,views) VALUES (?,?,?,?,?,0,1,NULL,\'post\',\'publish\',NULL,0,0,0,1,0,0)',(title,slug,int(time.time()),int(time.time()),body))
        con.execute('INSERT INTO typecho_relationships (cid,mid) VALUES (?,2)',(cursor.lastrowid,))
    print(f'Published {slug}; database backup {backup}')

if __name__=='__main__':
    main()
