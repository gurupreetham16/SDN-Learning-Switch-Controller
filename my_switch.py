from pox.core import core
from pox.lib.util import dpidToStr
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class MySwitch(object):
    
    def __init__(self, connection):
        self.connection = connection
        self.mac_to_port = {}  # MAC address table
        connection.addListeners(self)
        log.info("Switch %s is connected!" % dpidToStr(connection.dpid))

    def _handle_PacketIn(self, event):
        """Called every time a packet arrives that the switch doesn't know how to handle."""
        packet = event.parsed
        if not packet.parsed:
            return

        src_mac = str(packet.src)
        dst_mac = str(packet.dst)
        in_port = event.port

        # Learn source MAC -> port
        self.mac_to_port[src_mac] = in_port
        log.debug("Learned: MAC %s is on port %s" % (src_mac, in_port))

        # Look up destination
        if dst_mac in self.mac_to_port:
            out_port = self.mac_to_port[dst_mac]
            log.debug("Sending %s -> %s out port %s" % (src_mac, dst_mac, out_port))

            # Install a flow rule on the switch
            msg = of.ofp_flow_mod()
            msg.match.dl_dst = packet.dst
            msg.match.in_port = in_port
            msg.actions.append(of.ofp_action_output(port=out_port))
            self.connection.send(msg)

        else:
            # Flood if we don't know destination
            log.debug("Unknown destination %s — flooding" % dst_mac)
            out_port = of.OFPP_FLOOD

        # Send current packet
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.in_port = in_port
        msg.actions.append(of.ofp_action_output(port=out_port))
        self.connection.send(msg)


class MySwitchApp(object):

    def __init__(self):
        core.openflow.addListeners(self)
        log.info("MySwitch app started!")

    def _handle_ConnectionUp(self, event):
        """Called when a switch connects to the controller."""
        MySwitch(event.connection)


def launch():
    """Entry point — POX calls this when you load the module."""
    core.registerNew(MySwitchApp)
    log.info("MySwitch launching...")
