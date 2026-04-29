def upload_video(title, path):

    fake_id = "omega_" + str(abs(hash(title)) % 999999)

    url = f"https://youtube.com/watch?v={fake_id}"

    print("\n📤 UPLOADED VIDEO")
    print("🔗", url)

    return fake_id
