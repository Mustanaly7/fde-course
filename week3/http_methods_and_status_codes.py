# Practice: methods and status codes

# 1. Pick the method
# Task	                                        Method & path
# Show all of Bilal Traders' orders         	GET /orders?customer=Bilal Traders
# Mark order A102 as delivered	                PATCH /orders/A102 (body: {"status": "delivered"})
# Add a new order	                            POST /orders
# Remove a duplicate order, A107	            DELETE /orders/A107

# 2. Whose problem is it?

# 404 after GET /orders/A999 — Your problem (fix the request).
# 503 from a payment provider during a sale — Their problem (contact them).
# 401 from an API you called with a key copied from an email — Your problem (fix the request).
# 500 from your own API after you send an order with an empty customer name — Your problem, but on the server side this time (fix the server).

# 3. What went wrong?

# Their request was received and understood, but the data failed validation — specifically, total: -200 violates your API's rule that order totals must be greater than 0. This isn't a bug in your API; it's the API correctly rejecting invalid business data, exactly as designed. A 422 Unprocessable Entity means "I understood your request syntactically, but the data inside it doesn't meet the rules."
