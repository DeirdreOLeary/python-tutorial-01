new_bidder = "yes"
bids = {}

while new_bidder == "yes":
    name = str(input("What is your name? "))
    bid = int(input("What is your bid? £"))

    bids[name] = bid

    new_bidder = str(input("Is there another bidder? Type 'yes' or 'no' "))

    # "clear" the screen
    print("\n" * 100)

# Get the highest bid and winning bidder
winning_bid = max(bids.values())
winner = max(bids, key=bids.get)  # type: ignore

print(f"The winning bid is £{winning_bid} from {winner}!")
