
def can_access_document(user_id, document_owner_id):

    if user_id == document_owner_id:
        return True

    return False
