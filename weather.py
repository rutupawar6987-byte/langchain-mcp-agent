'''from mcp.server.fastmcp import FastMCP

mcp=FastMCP('weather')

async def get_weather(location:str)->str:
    '''
       # get the weather location'''
    #return " its always rainy in california"


# if __name__=="__main__":
#     mcp.run(transport='streamable-http')'''

# 


from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    return f"Its always rainy in los Angeles"

if __name__ == "__main__":
    mcp.run(transport="stdio")
