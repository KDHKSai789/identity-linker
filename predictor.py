def predict(username):

    return list(set([
        username,
        username+"123",
        "real_"+username,
        username+"_dev",
        username+"01",
        username.replace("_",".")
    ]))
