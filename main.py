from multi_agent import app

if __name__ == '__main__':
    print("Multi-Agent Finance System (type exit to quit)")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        print("\nAssistant: ", end="", flush=True)

        # Streaming Result
        for event in app.stream(
            {"input": user_input},
            stream_mode="values"
        ):
            if "output" in event:
                print(event["output"])


