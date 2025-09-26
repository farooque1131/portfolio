from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, Http404    
from django.urls import reverse  
from .models import posts, entryForm,Tags
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User
from .form import RegisterForm, postCreate, postComment
from django.contrib.auth.forms import AuthenticationForm#build in authentication form of django
from django.contrib.auth import authenticate,login, logout  #this function authenticate the credintials and wrong data give none output
from django.core.paginator import Paginator
from django.conf.urls.static import static # it is use to render images
from django.conf import settings
# Create your views here.

def home(request):
    all_post = posts.objects.all().order_by('-id')
   
   
    paginator = Paginator(all_post,3,orphans=1) # paginatort arrgument all_post(posts),(number of a posts at 1 page)4 the third paramitar in the is orphans ye last page ka content pichle page me dal deta hai jaise agar ab last page me 1 he content hoga toh woh pichele page pe dekha dega next page nahi banayega
   
    
    
    # this get request and get ORM cmd is used to fetch p=querry paramitar if the value is there it will show or else for no value it will show none but we dont want to show none if no value is avalible we want to show page 1 (p,1) and pass this variable in get_page() paramitar
    page = request.GET.get("p",1) 


    page_obj = paginator.get_page(page) # pass this variable in the render page in dictonary value
    
    return render(request, 'first/home.html',{'posts':page_obj})

def page(request, id):
    #this is the shortcut for get method in bracket mention the model name "posts" then filter which you want to retrive the data
    post = get_object_or_404(posts, id=id)
    if request.method=='POST':
        form= postComment(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user= request.user
            comment.save() 
            homeurl = reverse('page',args=[id])
            return HttpResponseRedirect(homeurl)

    else:
        form = postComment()
    return render(request, "first/page.html", {'post':post,'form':form,'comments':post.comment_set.all()})
    
def Myform(request):
    
    if request.method == 'POST':
        register = RegisterForm(request.POST)
        if register.is_valid():
           # Extract data from the form
           name = register.cleaned_data['name']
           password = register.cleaned_data['password']
           email = register.cleaned_data.get('email')  # optional email field

            # Create the user in the User model
           user = User.objects.create_user(username=name, password=password, email=email)
           register.save()  
           return redirect('all-data')
    else:
        register = RegisterForm()
    return render (request, "first/myform.html", {'register':register})
         

def alldata(request):
    all_data = entryForm.objects.all()
    return render(request,'first/alldata.html', {'all_data':all_data})

def update(request, id):
    update_data = entryForm.objects.get(id=id)
    if request.method == 'POST':
        #instance function work only for modelform not models and also clean
        form = RegisterForm(request.POST,instance=update_data)

        if form.is_valid():
            
            form.save()
            return HttpResponseRedirect('/forums/all-data')
    else:
        form = RegisterForm(instance=update_data)
    return render(request,'first/update.html',{'form':form})    
    
def delete_data(request, id):
    if request.method =='POST':
        data = entryForm.objects.get(id=id)
        data.delete()
    return HttpResponseRedirect('/forums/all-data')


def createPost(request):
    if not request.user.is_authenticated: # 'user' is request's attribute and not is_authenticated (not loged in) check
        return HttpResponseRedirect('/forums/login') 

    if request.method == "POST":
        created_post = postCreate(request.POST,request.FILES) # get data from the form
        if created_post.is_valid():
            post = created_post.save(commit=False)
            post.user = request.user
            post.save() 
            print(f"Saved image path: {post.post_image.url}")
            return redirect('home')
    else:
        created_post = postCreate()
    return render (request, "first/creation.html", {'created_post':created_post})

#def newpage(request, id):
    #reverse function is used to create dynamic url
    #url = reverse("page", args=[id  ])
    #return HttpResponseRedirect(url)


# login is shifted to django LoginView buildin login class
def aut_Login(request):
    if request.user.is_authenticated: # 'user' is request's attribute and is_authenticated (loged in) check
        return HttpResponseRedirect('/forums/home')
    else:    
        if request.method=='POST':
            log_page = AuthenticationForm(request=request,data=request.POST) #pass the requst and data
            if log_page.is_valid():
                username = log_page.cleaned_data['username']
                password = log_page.cleaned_data['password']
                user = authenticate(username=username,password=password)
                if user is not None:
                    login(request,user) # login is the buildin funtion and it also start session and store it
                    home = reverse('home')
                    return HttpResponseRedirect(home)

        log_page = AuthenticationForm() #build in authentication form of django 

        return render (request, 'first/login.html', {'log_page':log_page})
    

def aut_logot(request):
    logout(request) #logout it a buildin function which will clean the user session that will logout the user
    return HttpResponseRedirect('/forums/login')    



def page_tags(request, id):
   
    post = Tags.objects.get(id=id)
    print(post.posts_set.all())
    # Pass these posts to the template
    return render(request, 'first/tags.html', {'posts':post.posts_set.all()})# posts is same as looped in home.html thats why agar hum tags.html me loop na kare tho bhi ye chalega cuz hum posts ko page.html me loop kar rahe hai but posts he hona chahiye isska nam same as pages.html nahi toh kam nahi karega


def search(request):
    query = request.GET.get('query',None)   #request.GET fetch the url query from borwser
    post = posts.objects.filter(title__icontains=query)
    print(post)
    return render(request,'first/search.html',{"posts":post})