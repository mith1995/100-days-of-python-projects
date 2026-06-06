from art import logo

print(logo)


# TODO-3: Whether if new bids need to be added
bid = {}
bid_continue = True
while bid_continue:
    # TODO-1: Ask the user for input
    name = input("What is your name?: ")
    price = input("What is your bid?: $")

    # TODO-2: Save data into dictionary {name: price}
    # bid = {name: price}
    bid[name] = int(price)
    restart = input("Are there any other bidders? Type 'yes' or 'no'. \n").lower()
    if restart == "no":
        bid_continue = False

# TODO-4: Compare bids in dictionary

def find_highest_bidder(bid_list):
    highest_bid = 0
    winner = None
    for bidder in bid_list:
        if bid_list[bidder] > highest_bid:
            highest_bid = bid_list[bidder]
            winner = bid_key

    print(f"The winner is {winner} with a bid of ${highest_bid}")

find_highest_bidder(bid)


