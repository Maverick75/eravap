
from asyncio import run, sleep

from pymodbus.client.tcp import ModbusTcpClient
from pymodbus.framer import FramerType
from pprint import pprint
# import logging
# logging.basicConfig()
# log = logging.getLogger()
# log.setLevel(logging.DEBUG)

# Connect to the Modbus TCP server
client = ModbusTcpClient('0.0.0.0', port=5020, framer=FramerType.SOCKET)

async def main():
    client.connect()
    while True:
        try: 
            register_set1 = client.read_holding_registers(address=40061, count=8)
            register_set2 = client.read_holding_registers(address=40070, count=4)
            
            data = {}
            data['Battery Voltage (Vdc)'] = register_set1.registers[0] * 0.1 
            data['Oil Pressure (kPa)'] = register_set1.registers[1] * 0.1
            data['Oil temperature (°F)'] = register_set1.registers[2] * 0.1
            data['Coolant temperature (°C)'] = register_set1.registers[3] * 0.1
            data['Intake manifold temperature (°F)'] = register_set1.registers[4] * 0.1
            data['Fuel temperature (°F)'] = register_set1.registers[5] * 0.1
            data['Fuel rate (gal/hr)'] = register_set1.registers[6] * 0.05
            data['Engine speed (RPM)'] = register_set1.registers[7]
            data['Engine running time (seconds)'] = (register_set2.registers[0] << 16 | register_set2.registers[1]) * 0.1
            data['Total fuel consumption (gallons)'] = (register_set2.registers[2] << 16 | register_set2.registers[3]) * 0.1

            pprint(data)
            print("-----")
            await sleep(10)
        except BrokenPipeError as e:
            print("Connection to Modbus server lost:", e)
            client.close()
            client.connect()

if __name__ == "__main__":
    run(main())
