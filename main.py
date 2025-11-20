from memory import MemoryBank
from tools import GoogleSearchTool, ReverseImageSearchTool, MetadataTool, FactCheckAPITool
from logger import Logger
from agents import MisinfoDetectorAgent

def main():
    memory = MemoryBank()
    tools = {
        'google_search': GoogleSearchTool(),
        'reverse_image': ReverseImageSearchTool(),
        'metadata': MetadataTool(),
        'fact_check': FactCheckAPITool()
    }
    logger = Logger()

    agent = MisinfoDetectorAgent(memory, tools, logger)

    # Simulate user input
    content = "The Earth is flat."
    session_id = "session1"

    result = agent.verify_content(session_id, 'text', content)

    print("Verdict:", result['verdict'])
    print("Score:", result['score'])
    print("Reasons:", result['reasons'])
    print("Evidence:", result['evidence'])
    print("Metrics:", logger.get_metrics())
    print("Long-term Memory:", memory.get_long_term_memory())

if __name__ == "__main__":
    main()
