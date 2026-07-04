# Phase 08 – Resources

## Libraries / Tools (open-source)
- pymodbus — Modbus RTU/TCP in Python
- paho-mqtt + Eclipse Mosquitto — MQTT client + broker
- python-can + Linux `vcan` — CAN without hardware
- asyncua (opcua) — OPC UA server/client
- Eclipse Cyclone DDS / eProsima Fast DDS — DDS (ROS2 middleware)

## Docs / Specs
- Modbus spec — https://modbus.org
- MQTT spec — https://mqtt.org
- OPC UA — https://opcfoundation.org
- CAN / CAN FD (Bosch) overviews
- EtherCAT Technology Group overview
- DDS (OMG) — https://www.omg.org/dds

## Setup
- Linux virtual CAN: `sudo modprobe vcan; sudo ip link add dev vcan0 type vcan; sudo ip link set up vcan0`
- Run Mosquitto in Docker for MQTT labs.

## Interview Angle
- Explain why ROS2 uses DDS, what QoS profiles do, and Modbus vs MQTT tradeoffs.

Global: [../../REFERENCES.md](../../REFERENCES.md).
