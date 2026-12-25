import sarvamai
from flask import Blueprint


translate= Blueprint("Sarvam-translation", __name__)
# Using sarvam marurya tranlsation model 
@translate.route("/translation", methods=["POST"])
def transalte_text():
    pass