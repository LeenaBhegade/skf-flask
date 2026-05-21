from skf.database import db
from skf.database.kb_items import kb_items
from skf.api.security import log, val_num, val_alpha_num
from skf.api.pendo_tracking import track_event


def update_kb_item(kb_id, data):
    log("User requested update a specific kb item", "LOW", "PASS")
    val_num(kb_id)
    val_alpha_num(data.get('content'))
    val_alpha_num(data.get('title'))
    result = kb_items.query.filter(kb_items.kbID == kb_id).one()
    result.title = data.get('title')
    result.content = data.get('content')
    db.session.add(result)
    db.session.commit()
    track_event("knowledge_base_item_updated", properties={
        "kbId": kb_id,
        "title": data.get('title')
    })
    return {'message': 'KB item successfully updated'}


def get_kb_item(kb_id):
    log("User requested specific kb item", "LOW", "PASS")
    val_num(kb_id)
    result = kb_items.query.filter(kb_items.kbID == kb_id).one()
    return result


def get_kb_items():
    log("User requested list of kb items", "LOW", "PASS")
    result = kb_items.query.paginate(1, 500, False)
    return result
