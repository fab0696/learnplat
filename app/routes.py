from fastapi import APIRouter, Depends, Form, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.post import Post
from app.models.comment import Comment
from app.services.user import UserService
from app.services.post import PostService
from app.services.comment import CommentService
from app.schemas.user import UserCreate, UserUpdate
from app.schemas.post import PostCreate, PostUpdate
from app.schemas.comment import CommentCreate
from app.templating import templates

router = APIRouter(prefix="/app", tags=["Templates"])


@router.get("")
@router.get("/")
def index(request: Request, db: Session = Depends(get_db)):
    return templates.TemplateResponse(request, "index.html", {
        "user_count": db.query(User).count(),
        "post_count": db.query(Post).count(),
        "comment_count": db.query(Comment).count(),
    })


@router.get("/users")
def list_users(request: Request, db: Session = Depends(get_db)):
    service = UserService(db)
    users = service.get_users()
    return templates.TemplateResponse(request, "users/list.html", {"users": users})


@router.get("/users/new")
def create_user_form(request: Request):
    return templates.TemplateResponse(request, "users/create.html", {"user": None})


@router.post("/users/new")
def create_user_post(request: Request, given_name: str = Form(...), family_name: str = Form(...), email: str = Form(...), phone_number: str = Form(""), db: Session = Depends(get_db)):
    service = UserService(db)
    data = UserCreate(given_name=given_name, family_name=family_name, email=email, phone_number=phone_number or None)
    service.create_user(data)
    return RedirectResponse("/app/users", status_code=303)


@router.get("/users/{user_id}/edit")
def edit_user_form(request: Request, user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user(user_id)
    if not user:
        return RedirectResponse("/app/users", status_code=303)
    return templates.TemplateResponse(request, "users/create.html", {"user": user})


@router.post("/users/{user_id}/edit")
def edit_user_post(request: Request, user_id: int, given_name: str = Form(...), family_name: str = Form(...), email: str = Form(...), phone_number: str = Form(""), db: Session = Depends(get_db)):
    service = UserService(db)
    data = UserUpdate(given_name=given_name, family_name=family_name, email=email, phone_number=phone_number or None)
    service.update_user(user_id, data)
    return RedirectResponse(f"/app/users/{user_id}", status_code=303)


@router.post("/users/{user_id}/delete")
def delete_user_post(user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    service.delete_user(user_id)
    return RedirectResponse("/app/users", status_code=303)


@router.get("/users/{user_id}")
def detail_user(request: Request, user_id: int, db: Session = Depends(get_db)):
    service = UserService(db)
    user = service.get_user(user_id)
    if not user:
        return RedirectResponse("/app/users", status_code=303)
    return templates.TemplateResponse(request, "users/detail.html", {"user": user})


@router.get("/posts")
def list_posts(request: Request, db: Session = Depends(get_db)):
    service = PostService(db)
    posts = service.get_posts()
    return templates.TemplateResponse(request, "posts/list.html", {"posts": posts})


@router.get("/posts/new")
def create_post_form(request: Request, db: Session = Depends(get_db)):
    users = UserService(db).get_users()
    return templates.TemplateResponse(request, "posts/create.html", {"post": None, "users": users})


@router.post("/posts/new")
def create_post_post(request: Request, title: str = Form(...), content: str = Form(...), user_id: int = Form(...), db: Session = Depends(get_db)):
    service = PostService(db)
    data = PostCreate(title=title, content=content, user_id=user_id)
    service.create_post(data)
    return RedirectResponse("/app/posts", status_code=303)


@router.get("/posts/{post_id}/edit")
def edit_post_form(request: Request, post_id: int, db: Session = Depends(get_db)):
    service = PostService(db)
    post = service.get_post(post_id)
    if not post:
        return RedirectResponse("/app/posts", status_code=303)
    users = UserService(db).get_users()
    return templates.TemplateResponse(request, "posts/create.html", {"post": post, "users": users})


@router.post("/posts/{post_id}/edit")
def edit_post_post(request: Request, post_id: int, title: str = Form(...), content: str = Form(...), user_id: int = Form(...), db: Session = Depends(get_db)):
    service = PostService(db)
    data = PostUpdate(title=title, content=content)
    service.update_post(post_id, data)
    return RedirectResponse(f"/app/posts/{post_id}", status_code=303)


@router.post("/posts/{post_id}/delete")
def delete_post_post(post_id: int, db: Session = Depends(get_db)):
    service = PostService(db)
    service.delete_post(post_id)
    return RedirectResponse("/app/posts", status_code=303)


@router.post("/posts/{post_id}/comments")
def create_comment_on_post(request: Request, post_id: int, content: str = Form(...), user_id: int = Form(...), db: Session = Depends(get_db)):
    service = CommentService(db)
    data = CommentCreate(content=content, user_id=user_id, post_id=post_id)
    service.create_comment(data)
    return RedirectResponse(f"/app/posts/{post_id}", status_code=303)


@router.get("/posts/{post_id}")
def detail_post(request: Request, post_id: int, db: Session = Depends(get_db)):
    service = PostService(db)
    post = service.get_post(post_id)
    if not post:
        return RedirectResponse("/app/posts", status_code=303)
    users = UserService(db).get_users()
    return templates.TemplateResponse(request, "posts/detail.html", {"post": post, "users": users})


@router.get("/comments")
def list_comments(request: Request, db: Session = Depends(get_db)):
    service = CommentService(db)
    comments = service.get_comments()
    return templates.TemplateResponse(request, "comments/list.html", {"comments": comments})


@router.post("/comments/{comment_id}/delete")
def delete_comment_post(comment_id: int, db: Session = Depends(get_db)):
    service = CommentService(db)
    service.delete_comment(comment_id)
    return RedirectResponse("/app/comments", status_code=303)
