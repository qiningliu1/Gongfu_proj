from tqsdk import TqApi, TqAuth

api = TqApi(auth=TqAuth("klaus777","max941213"))

quote = api.get_quote("SHFE.ni2505")
print(quote.last_price,quote.volume)

#关闭api,释放资源
api.close()
