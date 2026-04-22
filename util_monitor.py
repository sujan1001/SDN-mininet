from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet.ipv4 import ipv4
import time

log = core.getLogger()

total_bytes = 0
start_time = time.time()

def _handle_PacketIn(event):
    global total_bytes

    packet = event.parsed
    if not packet.parsed:
        return

    # Count bytes
    total_bytes += len(event.ofp.data)

    # Block h1 (10.0.0.1)
    ip_packet = packet.find('ipv4')
    if ip_packet:
        if str(ip_packet.srcip) == "10.0.0.1":
            log.info("Blocked traffic from h1")
            return

    # Forward packet (flood)
    msg = of.ofp_packet_out()
    msg.data = event.ofp
    msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
    event.connection.send(msg)


def monitor():
    global total_bytes, start_time

    current_time = time.time()
    elapsed = current_time - start_time

    if elapsed == 0:
        return

    bandwidth = total_bytes / elapsed
    max_bw = 1000
    unused = max_bw - bandwidth
    utilization = (bandwidth / max_bw) * 100

    log.info("===== NETWORK UTILIZATION =====")
    log.info("Total Bytes: %d", total_bytes)
    log.info("Used Bandwidth (Bytes/sec): %.2f", bandwidth)
    log.info("Unused Bandwidth (Bytes/sec): %.2f", unused)
    log.info("Utilization (%%): %.2f%%", utilization)

    total_bytes = 0
    start_time = time.time()


def launch():
    log.info("Custom Utilization Monitor Controller Started")

    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)

    from pox.lib.recoco import Timer
    Timer(5, monitor, recurring=True)
