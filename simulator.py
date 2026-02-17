import asyncio

from pymodbus.server import ModbusSimulatorServer


async def simulate():
    simulator = ModbusSimulatorServer(
        json_file="setup.json",
        http_port=8080,
        modbus_server="eravap_ic",
        modbus_device="eravap",
    )

    await simulator.run_forever(only_start=False)


if __name__ == "__main__":
    asyncio.run(simulate())
    
