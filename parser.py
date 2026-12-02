import re

# рядок інтервалу: [  5]  0.00-1.00  sec  1.77 GBytes  15.1 Gbits/sec  0  1.50 MBytes
REGEXP = (r'\[\s*\d+\]\s+(?P<Interval>[\d.]+-[\d.]+)\s+sec\s+'
          r'(?P<Transfer>[\d.]+)\s+(?P<t_unit>[KMG]?)Bytes\s+'
          r'(?P<Bitrate>[\d.]+)\s+(?P<b_unit>[KMG]?)bits/sec\s+'
          r'(?P<Retr>\d+)\s+'
          r'(?P<Cwnd>[\d.]+)\s+(?P<c_unit>[KMG]?)Bytes')
KEYS = ('Interval', 'Transfer', 'Bitrate', 'Retr', 'Cwnd')

TO_MBYTES = {'': 1 / 1024 ** 2, 'K': 1 / 1024, 'M': 1, 'G': 1024}
TO_KBYTES = {'': 1 / 1024, 'K': 1, 'M': 1024, 'G': 1024 ** 2}
TO_MBITS = {'': 1e-6, 'K': 1e-3, 'M': 1, 'G': 1e3}


def parser(output):
    """Повертає список інтервалів: Transfer у MBytes, Bitrate у Mbits/sec, Cwnd у KBytes."""
    result = []
    for m in re.finditer(REGEXP, output):
        result.append({
            'Interval': m['Interval'],
            'Transfer': round(float(m['Transfer']) * TO_MBYTES[m['t_unit']], 2),
            'Bitrate': round(float(m['Bitrate']) * TO_MBITS[m['b_unit']], 2),
            'Retr': float(m['Retr']),
            'Cwnd': round(float(m['Cwnd']) * TO_KBYTES[m['c_unit']], 2),
        })
    return result
