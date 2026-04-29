def generate_variants(base):
    title = base["title"]

    return [
        {
            "version": "A",
            "title": f"{title} (explained simply)",
            "hook": base["hook"]
        },
        {
            "version": "B",
            "title": f"The truth about {title}",
            "hook": "Nobody talks about this..."
        },
        {
            "version": "C",
            "title": f"Why {title} is misunderstood",
            "hook": "This changes everything..."
        }
    ]
