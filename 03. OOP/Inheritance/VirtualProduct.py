from BaseProduct import BaseProduct

class VirtualProduct(BaseProduct):
    def __init__(self, name, description, price, download_link):
        super().__init__(name, description, price)
        self.download_link = download_link

    def get_details(self):
        return super().get_details() + f", Download Link: {self.download_link}"