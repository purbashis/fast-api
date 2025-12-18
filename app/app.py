from fastapi import FastAPI, HTTPException

from app.schemas import PostCreate, PostResponse


from app.db import Post, create_db_and_tables, get_async_session

from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager
from sqlalchemy import select



@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create database tables
    await create_db_and_tables()
    yield
    # Shutdown: Any cleanup can be done here if necessary

app = FastAPI(lifespan=lifespan)

text_posts = {
   1:{"title" : "Getting Started with APIs" , 
         "content" : "APIs are the backbone of modern web applications. They allow different systems to communicate seamlessly."
         
            },

2:{"title" : "Morning Meditation Benefits" , 
         "content" : "Starting your day with just 10 minutes of meditation can reduce stress and improve focus throughout the day."
         
            },

3:{"title" : "Best Coffee Brewing Methods" , 
         "content" : "From pour-over to French press, each brewing method brings out unique flavors in your coffee beans."
         
            },

4:{"title" : "Introduction to Python" , 
         "content" : "Python is a versatile programming language known for its readability and extensive library support."
         
            },

5:{"title" : "Urban Gardening Tips" , 
         "content" : "You don't need a big yard to grow your own vegetables. Balconies and windowsills can be perfect for small gardens."
         
            },

6:{"title" : "Photography Composition Rules" , 
         "content" : "The rule of thirds is just the beginning. Learn how leading lines and framing can transform your photos."
         
            }
,
7:{"title" : "Healthy Meal Prep Ideas" , 
         "content" : "Spend a few hours on Sunday preparing meals for the week. Your future self will thank you for the convenience."
         
            },

8:{"title" : "Learning a New Language" , 
         "content" : "Consistency is key when learning a new language. Practice for 15 minutes daily rather than cramming once a week."
         
            },
9:{"title" : "Traveling on a Budget" ,
         "content" : "With careful planning, you can explore new destinations without breaking the bank. Look for deals on flights and accommodations."
         
            },
10:{"title" : "The Art of Mindful Living" ,
         "content" : "Mindfulness is about being present in the moment. It can enhance your overall well-being and reduce anxiety."
         
            }
}

@app.get("/posts")

def get_all_posts(limit: int):
   if limit:
      return list(text_posts.values())[:limit]
   return text_posts


@app.get("/posts/{id}")

def get_post(id: int) -> PostResponse:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    
    return text_posts.get(id)
 
 
 

@app.post("/posts")

def create_post(post: PostCreate) -> PostResponse:
   new_post = {"title": post.title, "content": post.content}
   
   text_posts[max(text_posts.keys()) + 1]   = new_post
   return new_post
   
   
   
@app.delete("/posts/{id}")

def delete_post(id: int):
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found")
    
    del text_posts[id]
    return {"detail": "Post deleted successfully"}