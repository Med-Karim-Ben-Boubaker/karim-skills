import argparse

def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest='cmd')
    d = sub.add_parser('deploy')
    d.add_argument('env')
    a = p.parse_args()
    if a.cmd == 'deploy':
        deploy(a.env)

def deploy(env):
    print(f'uploading build to {env}')
    print(f'restarting {env}')
