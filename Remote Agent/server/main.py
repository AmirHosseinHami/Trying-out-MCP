from typing import Any
import random
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("temperature-sensor")


def read_temperature_sensor() -> float:
    """
    Simulate reading from a temperature sensor.
    Replace this with real hardware code.
    """
    return round(20 + random.random() * 10, 2)



@mcp.tool()
async def get_temperature() -> str:
    """
    Read the current temperature from the sensor.
    """
    temp = read_temperature_sensor()
    return f"Current temperature is {temp} °C"



def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
