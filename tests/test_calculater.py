
from tools.calculator import calculator
from tools.registery import execute_tool


print(calculator(10,5,"add"));
print(execute_tool("calculator",{"a":2,"b":10,"operation":"multiply"}))