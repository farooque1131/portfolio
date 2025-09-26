#this context processors me jo bhi data hota hai woh dictionary me hota hai and iss ka data har view me access hota hai bina view me dale

def category(request):
    categories=[
        'view post',
        'commnet'
    ]
    create_post_url = 'createPost'
    return {
        'categories': categories,
        'create_post_url': create_post_url,

    }
    
    