"""Read-only project inventory. Never execute project commands or read credentials."""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

MARKS = {
    'SKILL.md':'Agent Skill', 'package.json':'JavaScript / TypeScript', 'pyproject.toml':'Python', 'requirements.txt':'Python',
    'Cargo.toml':'Rust', 'go.mod':'Go', 'pom.xml':'Java', 'gradlew':'Gradle', 'gradlew.bat':'Gradle',
    'build.gradle':'Gradle', 'build.gradle.kts':'Gradle', 'AndroidManifest.xml':'Android',
    'pubspec.yaml':'Dart / Flutter', 'Package.swift':'Swift', 'CMakeLists.txt':'CMake',
    'project.config.json':'小程序候选', 'tauri.conf.json':'Tauri', 'project.godot':'Godot',
    'Dockerfile':'容器构建', 'Makefile':'Make', 'ProjectVersion.txt':'Unity 候选',
    '.xcodeproj':'Xcode', '.sln':'.NET / Visual Studio', '.csproj':'C#', '.ino':'Arduino'}
SKIP = {'node_modules','dist','build','target','vendor','venv','__pycache__','out','bin','obj','secrets','credentials','private','cache','coverage','outputs','storage','backups','work'}
DOCS = {'readme.md','agents.md','changelog.md','roadmap.md','operations.md','contributing.md','makefile','gradlew','gradlew.bat','dockerfile'}
LOCKS = {'go.sum','package-lock.json','npm-shrinkwrap.json','bun.lockb','yarn.lock','pnpm-lock.yaml'}

def inspect(root):
    root = Path(root).resolve(strict=True)
    if not root.is_dir():
        raise NotADirectoryError(root)
    result = {'status':'仅识别线索，未构建、未验证','modules':[], 'entries':[], 'locks':[], 'limited':False}
    skill = (root/'SKILL.md').is_file()
    pending = [(root,0)]
    budget = 3000
    while pending and budget:
        folder,depth = pending.pop(0)
        try:
            with os.scandir(folder) as it:
                for entry in it:
                    budget -= 1
                    if budget <= 0:
                        result['limited'] = True
                        break
                    n = entry.name
                    if skill and not depth and n in ('assets','references','evals'):
                        continue
                    if n.startswith('.') or n.lower() in SKIP or entry.is_symlink():
                        continue
                    f = Path(entry.path)
                    if getattr(entry.stat(follow_symlinks=False),'st_file_attributes',0) & 1024:
                        continue
                    rel = f.relative_to(root).as_posix()
                    if entry.is_dir(follow_symlinks=False):
                        if f.suffix == '.xcodeproj':
                            result['modules'].append({'file':rel,'type':'Xcode'})
                        elif depth < 5:
                            pending.append((f,depth+1))
                        else:
                            result['limited'] = True
                        continue
                    if not entry.is_file(follow_symlinks=False):
                        continue
                    if n.lower() in DOCS:
                        result['entries'].append(rel)
                    if n in LOCKS or n.endswith('.lock'):
                        result['locks'].append(rel)
                    kind = MARKS.get(n) or MARKS.get(f.suffix)
                    if not kind:
                        continue
                    item = {'file':rel,'type':kind}
                    if n=='package.json' and entry.stat().st_size <= 512000:
                        try:
                            pkg=json.loads(f.read_text(encoding='utf-8-sig'))
                            if isinstance(pkg,dict):
                                scripts=pkg.get('scripts')
                                if isinstance(scripts,dict):
                                    item['targets']=[k for k in ('dev','start','test','lint','build','check','typecheck') if k in scripts]
                                version=pkg.get('version')
                                if isinstance(version,str) and re.fullmatch(r'\d+(?:\.\d+){1,3}(?:-[a-zA-Z0-9.-]{1,32})?',version):
                                    item['version']=version
                        except (ValueError,RecursionError):
                            item['warning']='清单不可解析'
                    result['modules'].append(item)
        except OSError:
            result['limited']=True
    if not result['modules']:
        result['next']='未识别工程。先核对目录、使用场景或官方构建入口。'
    else:
        result['next']='优先读现有入口和锁文件，再核对平台、命令与最近可用版本。'
    if (root/'.git').exists() and not (root/'.git').is_symlink():
        def git(*args):
            return subprocess.run(['git','--no-optional-locks','-c','core.fsmonitor=false','-c','core.untrackedCache=false',*args],cwd=root,capture_output=True,timeout=5,check=True).stdout
        try:
            head=git('rev-parse','--short','HEAD').strip().decode('ascii')
            status=git('diff','--cached','--name-only','--no-ext-diff','--no-textconv','-z','--no-renames','--ignore-submodules=all')
            result['git']={'head':head,'staged_entries':status.count(b'\0')}
        except (OSError,subprocess.SubprocessError,UnicodeError):
            result['git']='无可读提交或状态不可用'
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    try:
        data=inspect(args.root)
    except OSError:
        parser.error('结论：目录不存在或无法读取（退出码 2）')
    if args.json:
        print(json.dumps(data,ensure_ascii=False,indent=2))
    else:
        print(data['status'])
        for item in data['modules'][:20]:
            print(item['type'],item['file'],item.get('version',''),','.join(item.get('targets',[])),item.get('warning',''))
        print('文档及入口',data['entries'][:10], '锁文件',data['locks'][:10])
        if 'git' in data: print('Git',data['git'])
        if data['limited'] or len(data['modules'])>20: print('部分范围未展示或未读取，请定点核查。')
        print(data['next'])
        print('结论：只读识别结束（退出码 0），项目可用性待验证。')
