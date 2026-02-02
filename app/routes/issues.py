import uuid
from fastapi import APIRouter, HTTPException, status
from app.schemas import  issue_out , issue_update , issue_status ,  issue_create
from app.storage import save_data, load_data

router = APIRouter(prefix="/api/v1/issues",tags=["issues"])
@router.get("/",response_model=list[issue_out])
async def list_issues():
    """List all issues"""
    issues=load_data()
    return issues
@router.post("/",response_model=issue_out,status_code=status.HTTP_201_CREATED   )
def create_issue(issue:issue_create):
    issues=load_data()
    new_issue={
        "id": str(uuid.uuid4()),
        "title": issue.title,
        "description": issue.issue_descrption,
        "status": issue_status.open,
        "priority": issue.priority
        }
    issues.append(new_issue)
    save_data(issues)
    return new_issue
@router.get("/{issue_id}",response_model=issue_out)
def one_issue(id : str):
    issues=load_data()
    for issue in issues:
        if issue["id"]==id: 
           return issue
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="issue not found")
@router.put("/{issue_id}",response_model=issue_out)
def modyfiy_issue(issue_id : str , issue:issue_update):
    issues=load_data()
    for index,issue_copy in enumerate(issues):
        if issue_copy["id"]==issue_id:
           updated_issue=issue_copy.copy()
           if issue.title is not None:
              updated_issue["title"]=issue.title
           if issue.issue_descrption is not None:
              updated_issue["description"]=issue.issue_descrption
           if issue.status is not None:
              updated_issue["status"]=issue.status  
           if issue.priority is not None:
              updated_issue["priority"]=issue.priority  
           issues[index]=updated_issue
           save_data(issues)
           return updated_issue
      
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="issue not found")
@router.delete("/{n}",status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id : str):
    issues=load_data()
    for index,issue in enumerate(issues):
        if issue_id==issue["id"]:
           issues.pop(index)
           save_data(issues)
           return "issue deleted "    
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="issue not found")