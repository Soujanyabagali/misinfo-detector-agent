# Misinformation Detector Agent

## Track: Agents for Good

## Problem Pitch
Misinformation spreads rapidly online, causing harm to communities. I will build a Misinformation Detector Agent to verify text, images, and links against reliable sources, providing verdicts, scores, reasons, and evidence to help users identify false information.

## Key Concepts Demonstrated
1. **Multi-agent system**: Parallel agents for different verification aspects (text, image, link).
2. **Tools**: Custom tools for Google search, reverse image search, metadata extraction, and fact-checking API.
3. **Sessions & Memory**: Sessions for ongoing verifications and long-term memory for past checks.
4. **Observability**: Logging, tracing, and metrics for agent performance.

## Features
- Verify text claims for truthfulness.
- Check images for manipulation or context.
- Validate links for credibility.
- Provide detailed verdicts with scores, reasons, and evidence.
- Maintain memory of past verifications.
- Log actions and collect metrics.

## How to Run
1. Ensure Python 3.x is installed.
2. Run `python main.py`.
3. The demo will verify a sample claim and print the results.

## Code Structure
- `main.py`: Entry point with demo.
- `agents.py`: Multi-agent classes.
- `tools.py`: Custom tools.
- `memory.py`: Sessions and memory management.
- `logger.py`: Observability.
- `notebook.ipynb`: Kaggle notebook version.
