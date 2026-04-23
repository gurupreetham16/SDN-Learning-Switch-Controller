# SDN Learning Switch Controller

A software-defined networking (SDN) project that implements a learning switch 
controller using the POX framework and Mininet network emulator on Ubuntu Linux.

## What This Project Does

This project simulates a real SDN environment where:
- A centralized POX controller manages all forwarding decisions
- An Open vSwitch acts as the data plane switch
- 3 virtual hosts communicate through the switch
- The controller learns MAC addresses dynamically and installs flow rules

## Project Structure

pox/
└── ext/
    └── my_switch.py    # Custom SDN learning switch controller

## Prerequisites

- Ubuntu Linux
- Python 3.x
- Mininet
- POX Controller
- Open vSwitch

## Installation

### 1. Install Mininet
sudo apt-get install mininet

### 2. Clone POX
git clone https://github.com/noxrepo/pox.git
cd pox

### 3. Add the controller
cp my_switch.py pox/ext/

## How to Run

### Step 1 — Start the POX controller (Terminal 1)
cd ~/pox
python3 pox.py log.level --DEBUG my_switch

### Step 2 — Start Mininet topology (Terminal 2)
sudo mn --topo single,3 --mac --arp --switch ovsk --controller remote,ip=127.0.0.1

### Step 3 — Test connectivity
mininet> pingall
mininet> h1 ping h2 -c 5
mininet> sh ovs-ofctl dump-flows s1

## How It Works

1. Switch connects to POX controller on port 6633 via OpenFlow 1.0
2. Unknown packets are sent to the controller (PacketIn event)
3. Controller learns the source MAC address and which port it came from
4. If destination is unknown — controller floods the packet
5. Once destination is learned — controller installs a flow rule on the switch
6. Future packets are forwarded directly by the switch (no controller involved)

## Results

- 0% packet loss across all hosts
- First ping latency: ~45ms (via controller)
- Subsequent ping latency: ~0.07ms (via flow rules)

## Key Concepts Demonstrated

- SDN control plane vs data plane separation
- OpenFlow protocol communication
- MAC learning and flow rule installation
- Flooding for unknown destinations
- Reactive flow programming

## Author

- Name: Gurudu Guru Preetham
- SRN: PES2UG24CS174
- PES University
