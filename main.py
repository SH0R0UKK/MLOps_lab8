import asyncio
# We remove Console for the pipeline logic to access data directly, 
# but we can still use it if we stream specifically. 
# For clarity in a sequential chain, standard printing is often clearer.
from agents import reporting_team, editorial_team

async def main():
    task = "Write a newsletter intro about the current status of Nvidia (NVDA) stock."
    
    print(f"--- Starting News Pipeline Workflow ---")
    print(f"User Task: {task}\n")

    # --- Step 1: Reporting Team (Gather Data) ---
    print("\n>>> 1. Running Reporting Team...")
    # Run the team and await the final result object
    report_result = await reporting_team.run(task=task)
    
    # Print the interaction
    for msg in report_result.messages:
        print(f"\n[{msg.source}]: {msg.content}")

    # CAPTURE THE HANDOFF DATA
    # The last message from the Reporter is the raw facts we need.
    raw_data = report_result.messages[-1].content
    print(f"\n>>> Handoff Data (Passing to Editor): {raw_data[:100]}...")

    # --- Step 2: Editorial Team (Refine Data) ---
    print("\n>>> 2. Running Editorial Team...")
    # We pass the 'raw_data' from Step 1 as the new 'task' for Step 2
    final_result = await editorial_team.run(task=raw_data)

    # Print the interaction
    for msg in final_result.messages:
        print(f"\n[{msg.source}]: {msg.content}")

    print("\n--- Workflow Finished ---")

if __name__ == "__main__":
    asyncio.run(main())