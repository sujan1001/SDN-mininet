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

##  Test Scenarios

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


* ping results
  <img width="1214" height="768" alt="image" src="https://github.com/user-attachments/assets/b27bf812-cd0c-4f40-bc5b-4915f5f45579" />
  <img width="1214" height="768" alt="image" src="https://github.com/user-attachments/assets/828f3c23-e033-447f-84ff-3a8301b07a49" />

* iperf output
  <img width="1214" height="768" alt="image" src="https://github.com/user-attachments/assets/22627b90-2885-4b80-ac17-10473eed8ef2" />
  <img width="1214" height="768" alt="image" src="https://github.com/user-attachments/assets/a4c25e89-ec61-49fa-a32b-fe5f0449035b" />

---

##  Key Concepts

* SDN architecture (control vs data plane)
* OpenFlow communication
* Flow rule installation
* Network monitoring

---

##  Conclusion

This project demonstrates how SDN enables centralized control and real-time monitoring of network behavior using programmable logic in the controller.
