import qrcode

url = "https://www.amazon.co.uk/Microphone%EF%BC%8C2-2m-Adjustable-Canceling-Headset%EF%BC%8CMulti-Use-PC%EF%BC%8CLaptop%EF%BC%8Cetc-Black/dp/B08MF98TCY/ref=sr_1_10?crid=NFCLJZIZ4LTN&dib=eyJ2IjoiMSJ9.J9KONkc3s21TCUVybMlZh_6KchEzcpXx6HzDAw9JTVEHcgQLw7JtBmixc5LDqSTzpVtu9EPWW-J5LWeYjht_U30znLvOuhmvcsN4HxCAQ5WHxpa01sDtMSUsa8bz0G-_nTsXU2yMtedOWOoHP4q8Z6NullwTMPrz5smhEc11iAhNCuekyF7tFQGEMN2CkpEhfmacDcCScZ2uPusN9jxETg_gXF5HvmsfmA8FKPMtks8.jyCwB9FyekYMSoRGqOi_YaUCaZzEsvNR57mdCWXV0jg&dib_tag=se&keywords=laptop%2Bheadsets%2Bwith%2Bmicrophone&qid=1720454218&sprefix=laptop%2Bheadsets%2Caps%2C61&sr=8-10&th=1"
qr = qrcode.make(url)
qr.save("amazon2.png")
