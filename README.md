# SDN Network Utilization Monitor using Mininet & POX

## Problem Statement

This project demonstrates an SDN-based solution using Mininet and the POX controller to monitor network utilization and implement traffic control using OpenFlow.

---

##  Objectives

* Demonstrate controller–switch interaction
* Implement flow rule logic (match–action)
* Monitor network utilization dynamically
* Demonstrate traffic blocking behavior

---

##  Tools Used

* Mininet (Network Emulator)
* POX Controller
* OpenFlow Protocol
* iperf (throughput testing)
* ping (latency testing)

---

##  Topology

* Single switch topology
* Multiple hosts (configurable)

Example:

```bash
sudo mn --controller=remote,ip=127.0.0.1,port=6633 --topo=single,3
```

---

##  Controller Logic

* Handles `packet_in` events
* Counts packet bytes
* Calculates:

  * Total Bytes
  * Bandwidth Usage
  * Utilization %
* Implements optional traffic blocking (based on IP)

---

##  Setup Instructions

### 1. Install Dependencies

```bash
sudo apt update
sudo apt install mininet git -y
git clone https://github.com/noxrepo/pox.git
```

### 2. Run Controller

```bash
cd ~/pox
python3.9 pox.py misc.util_monitor
```

### 3. Run Mininet

```bash
sudo mn -c
sudo mn --controller=remote,ip=127.0.0.1,port=6633 --topo=single,3
```

---

## 🧪 Test Scenarios

###  Scenario 1: Normal Connectivity

```bash
pingall
```



###  Scenario 2: Throughput Test

```bash
h1 iperf -s &
h2 iperf -c h1
```

---

##  Sample Output

* Network utilization logs printed periodically
* Flow table entries
* Ping results
* iperf throughput

---

##  Proof of Execution

(Add screenshots in /screenshots folder)

* ping results
* iperf output
* controller logs
* flow table (`ovs-ofctl dump-flows s1`)

---

##  Key Concepts

* SDN architecture (control vs data plane)
* OpenFlow communication
* Flow rule installation
* Network monitoring

---

##  Conclusion

This project demonstrates how SDN enables centralized control and real-time monitoring of network behavior using programmable logic in the controller.
