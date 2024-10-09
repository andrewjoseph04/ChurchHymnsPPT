import subprocess

def run_script(script_name):
    result = subprocess.run(['python', script_name], capture_output=True, text=True)
    if result.returncode == 0:
        print(f'{script_name} ran successfully')
        print(result.stdout)
    else:
        print(f'Error running {script_name}')
        print(result.stderr)

def main():
    scripts = [
        'setup_db.py',
        'clear_database.py',
        'extract_and_insert_songs.py',
        'app.py'  # This will keep running, so it should be the last script
    ]
    for script in scripts:
        run_script(script)

if __name__ == '__main__':
    main()
