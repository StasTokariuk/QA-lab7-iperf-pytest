import subprocess
import sys

import parser

server_ip = '192.168.31.155'


def client(server_ip, *extra_args):
    """Запускає iperf3-клієнт, повертає (stdout, stderr)."""
    proc = subprocess.Popen(['iperf3', '-c', server_ip, '-i', '1', *extra_args],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return proc.communicate(timeout=60)


if __name__ == '__main__':
    result, error = client(server_ip, *sys.argv[1:])  # напр. -b 10M

    if error:
        print(error)
        sys.exit(1)

    result_list = parser.parser(result)
    print(f'Інтервалів: {len(result_list)}, з них Transfer > 2 та Bitrate > 20:')
    for value in result_list:
        if value['Transfer'] > 2 and value['Bitrate'] > 20:
            print(value)
