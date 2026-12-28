import asyncio
from semantic_kernel import Kernel
from semantic_kernel.functions import kernel_function

class Policy:
    @kernel_function(description="Get the return period in days")
    def days(self) -> int:
        return 30

async def main():
    kernel = Kernel()
    kernel.add_plugin(Policy(), plugin_name="policy")
    result = await kernel.invoke(plugin_name="policy", function_name="days")
    print(result.value)

asyncio.run(main())
