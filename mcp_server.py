from mcp.server.fastmcp import FastMCP

# Create the server
mcp = FastMCP("cloud-tools")

# Register the tool using decorator
@mcp.tool()
def get_ec2_count(region: str = "us-east-1") -> str:
    """Returns how many ec2 instances are running in region."""
    return f"3 EC2 instances running in {region}"

@mcp.tool()
def check_security_risk(resource_id: str) -> dict:
    """Check if a resource has known security issue."""
    findings = {
        "sg-001", {"risk": "HIGH", "reason": "Port 22 open to 0.0.0.0/0"},
        "sg-002", {"risk": "LOW", "reason": "No issues found!"}
    }
    return findings.get(resource_id, {"risk": "UNKNOWN", "reason": "Not found!"})

# Run the server
if __name__ == "__main__":
    mcp.run()