import parser

MIN_TRANSFER = 2    # MBytes
MIN_BITRATE = 20    # Mbits/sec


class TestSuite:

    def test_iperf3_client_connection(self, client):
        """TC-01: немає помилок, у кожному інтервалі Transfer > 2 та Bitrate > 20."""
        stdout, error, error_serv = client

        assert not error_serv
        assert not error

        intervals = parser.parser(stdout)
        assert intervals
        for value in intervals:
            assert value['Transfer'] > MIN_TRANSFER and value['Bitrate'] > MIN_BITRATE
