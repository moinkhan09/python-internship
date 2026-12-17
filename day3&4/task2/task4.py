subscribers = {
    "rahul@gmail.com",
    "amit@gmail.com",
    "priya@gmail.com"
}

customers = {
    "amit@gmail.com",
    "neha@gmail.com",
    "karan@gmail.com"
}

not_purchased = subscribers - customers
not_subscribed = customers - subscribers

print("Subscribers who never purchased:", not_purchased)
print("Customers who never subscribed:", not_subscribed)
