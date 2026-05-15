from queue import Queue

# Ordered snapshot of customer rows fetched from DB
customers_list = []

# Fast lookup: { customer_id: customer_row_tuple }
customers_dict = {}

# FIFO processing queue for pending operations
customer_queue = Queue()
