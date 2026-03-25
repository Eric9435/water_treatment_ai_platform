from pymodbus.client import ModbusTcpClient
import time

from core.realtime.data_buffer import global_buffer


def read_modbus(host: str, port: int = 502):
    client = ModbusTcpClient(host, port=port)

    while True:
        rr = client.read_holding_registers(0, 10)
        if rr.isError():
            continue

        record = {
            f"reg_{i}": rr.registers[i]
            for i in range(len(rr.registers))
        }

        global_buffer.add(record)
        time.sleep(1)
