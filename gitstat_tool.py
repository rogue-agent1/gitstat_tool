#!/usr/bin/env python3
"""gitstat_tool - Git repository statistics. Zero deps."""
import sys,subprocess,os,json
def run(cmd):return subprocess.run(cmd,capture_output=True,text=True,cwd=sys.argv[1] if len(sys.argv)>1 else '.').stdout
def main():
    commits=run(['git','rev-list','--count','HEAD']).strip()
    branch=run(['git','branch','--show-current']).strip()
    authors=run(['git','shortlog','-sn','--no-merges','HEAD']).strip().split('\n')
    first=run(['git','log','--reverse','--format=%ci','--max-count=1']).strip()[:10]
    last=run(['git','log','--format=%ci','--max-count=1']).strip()[:10]
    files=run(['git','ls-files']).strip().split('\n')
    print(f'Branch:     {branch}')
    print(f'Commits:    {commits}')
    print(f'Files:      {len(files)}')
    print(f'First:      {first}')
    print(f'Latest:     {last}')
    print(f'\nTop authors:')
    for a in authors[:5]:print(f'  {a.strip()}')
if __name__=='__main__':main()
