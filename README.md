# tiffin-orders
Orders API (FastAPI). An order goes placed -> accepted -> ready -> picked-up -> delivered; it can be cancelled before
it is ready. Publishes order events on the `orders` topic. Depends on tiffin-common==1.2.0.
