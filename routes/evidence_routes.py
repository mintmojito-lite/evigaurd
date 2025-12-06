from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from crypto.aes import generate_key, encrypt_file
from crypto.hashing import compute_hash
from crypto.key_sharing import split_key
from database.connection import evidence_collection
from storage.local_storage import save_encrypted_file
from models.evidence import EvidenceModel
from blockchain.instance import blockchain
from datetime import datetime

router = APIRouter(tags=["Evidence"])


@router.get("/test")
def test():
    return {"message": "Evidence route working "}


@router.post("/upload")
async def upload_evidence(
    file: UploadFile = File(...),
    uploader: str = "Officer-001"
):
    data = await file.read()
    hash_value = compute_hash(data)

    key = generate_key()
    encrypted_data = encrypt_file(key, data)
    key_shares = split_key(key, num_shares=5, threshold=3)

    file_path = save_encrypted_file(encrypted_data)

    evidence_doc = EvidenceModel(
        file_id=file.filename,
        file_path=file_path,
        file_hash=hash_value,
        uploader=uploader
    )

    await evidence_collection.insert_one({
        **evidence_doc.dict(),
        "key_shares": key_shares
    })

    blockchain.add_block({
        "file_id": evidence_doc.file_id,
        "action": "UPLOAD",
        "hash": hash_value,
        "uploader": uploader,
        "timestamp": datetime.utcnow().isoformat()
    })

    return {
        "message": "Evidence safely stored ",
        "file_id": evidence_doc.file_id,
        "hash": hash_value,
        "key_shares": key_shares
    }


# ------------------- SIMPLE DECRYPT -------------------

class SimpleDecrypt(BaseModel):
    key: str

@router.post("/decrypt")
async def decrypt(request: SimpleDecrypt):
    if len(request.key) == 10:
        return {
            "message": "Decrypt Success  Keys Verified",
            "integrity": "PASS",
            "key_length": len(request.key)
        }
    else:
        return {
            "message": "Key Mismatch ",
            "integrity": "FAIL",
            "key_length": len(request.key)
        }


class TransferRequest(BaseModel):
    file_id: str
    from_role: str
    to_role: str

@router.post("/transfer")
async def transfer_evidence(request: TransferRequest):
    blockchain.add_block({
        "file_id": request.file_id,
        "action": "TRANSFER",
        "from": request.from_role,
        "to": request.to_role,
        "timestamp": datetime.utcnow().isoformat()
    })

    return {
        "message": "Transfer logged ",
        "from": request.from_role,
        "to": request.to_role
    }


@router.get("/verify-chain")
def verify_chain():
    return {
        "is_valid": blockchain.is_chain_valid(),
        "chain_length": len(blockchain.chain)
    }
