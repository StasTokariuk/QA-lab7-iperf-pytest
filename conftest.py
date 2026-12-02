import os
import subprocess
import time

import paramiko
import pytest

server_ip = '192.168.31.155'
username = 'tokariuk'
key_file = os.path.expanduser('~/.ssh/lab7_iperf')  # ключ замість пароля
server_port = 5201


def pytest_addoption(parser):
    parser.addoption('--bandwidth', default=None, help='обмеження швидкості клієнта (-b)')
    parser.addoption('--client-port', type=int, default=server_port, help='порт клієнта')


@pytest.fixture(scope='function')
def server():
    """Піднімає iperf3-сервер по ssh, повертає помилку сервера."""
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(server_ip, username=username, key_filename=key_file)

    stdin, stdout, stderr = ssh.exec_command(f'iperf3 -s -1 -p {server_port}')
    time.sleep(1)
    error = ''
    if stdout.channel.exit_status_ready():  # сервер одразу завершився
        error = stderr.read().decode()
    print(f'\n    > server started, error: {error!r}')

    yield error

    if not stdout.channel.exit_status_ready():
        ssh.exec_command(f'pkill -f "iperf3 -s -1 -p {server_port}"')
    ssh.close()
    print('    > ssh closed')


@pytest.fixture(scope='function')
def client(server, request):
    """Запускає iperf3-клієнт, повертає (stdout, stderr, помилка сервера)."""
    cmd = ['iperf3', '-c', server_ip, '-i', '1',
           '-p', str(request.config.getoption('--client-port'))]
    if request.config.getoption('--bandwidth'):
        cmd += ['-b', request.config.getoption('--bandwidth')]

    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return proc.stdout, proc.stderr, server
