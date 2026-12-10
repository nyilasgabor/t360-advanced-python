from BaseProduct import BaseProduct

class VirtualProduct(BaseProduct):
    def __init__(self, name, description, price, download_link):
        super().__init__(name, description, price)
        self.download_link = download_link
        