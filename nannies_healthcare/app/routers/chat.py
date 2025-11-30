from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from app.services.loader import load_json_file, get_item_by_id

router = APIRouter()

@router.get("/", summary="Get all chat data", description="Retrieve all chat entries from the database")
async def get_all_chat() -> Dict[str, Any]:
    """
    Get all chat data from chat.json
    """
    try:
        data = load_json_file("chat.json")
        return {
            "count": len(data),
            "data": data
        }
    except FileNotFoundError:
        return {
            "count": 0,
            "data": [],
            "message": "No chat data found"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading chat data: {str(e)}")

@router.get("/{item_id}", summary="Get chat by ID", description="Retrieve a specific chat entry by its ID")
async def get_chat_by_id(item_id: str) -> Dict[str, Any]:
    """
    Get a specific chat entry by ID
    """
    try:
        data = load_json_file("chat.json")
        item = get_item_by_id(data, item_id)
        
        if item is None:
            raise HTTPException(status_code=404, detail=f"Chat entry with ID '{item_id}' not found")
        
        return item
    except HTTPException:
        raise
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Chat data file not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading chat data: {str(e)}")
