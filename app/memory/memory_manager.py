from app.core.database import SessionLocal
from app.models.user_memory import  UserMemory

def save_memory(memory_key , memory_value , memory_type , source = None):

    db = SessionLocal()

    try :
        memory = UserMemory(
            memory_key = memory_key,
            memory_value = str(memory_value),
            memory_type = memory_type,
            source = source
        )

        db.add(memory)

        db.commit()
        db.refresh(memory)

        return {
            "success" : True ,
            "memory_id":memory.id,
            "memory_key" : memory.memory_key,
            "memory_value" : memory.memory_value
        } 

    except Exception as error:
        db.rollback()

        return {
            "success" : False,
            "error" : error
        }

    finally :
        db.close()

def get_memory(memory_key):

    db = SessionLocal()

    try:

        memory = (
            db.query(UserMemory).filter(UserMemory.memory_key == memory_key).first()

        )

        if memory is None:
            return None

        return {
            "id" : memory.id,
            "memory_key" : memory.memory_key,
            "memory_value" : memory.memory_value,
            "memory_type" : memory.memory_type,
            "source" : memory.source
        }

    finally :
        db.close()

def update_memory(memory_key , new_value):

    db = SessionLocal()

    try:
        memory = (
            db.query(UserMemory).
            filter(UserMemory.memory_key == memory_key)
            .first()
        )

        if memory is None :
            return {
                "success" : False ,
                "message" : "Memory not found"
            }

        memory.memory_value = str(new_value)

        db.commit()

        return {
            "success" : True ,
            "message" : "Memory updated successfully.",
            "memory_key" : memory.memory_key,
            "memory_value" : memory.memory_value
        }

    except Exception as error:
        db.rollback()

        return {
            "success" : False ,
            "error" : str(error)
        }

    finally:
        db.close()



def delete_memory(memory_key) :

    db = SessionLocal()

    try :

        memory = (
            db.query(UserMemory).filter(UserMemory.memory_key == memory_key).first()
        )
        if memory is None :

            return {
                "success" : False , 
                "message" : "Memory not found."
            }

        db.delete(memory)
        db.commit()

        return {
            "success" : True ,
            "message" : "Memory deleted succesfully."
        }
    except Exception as error:

        db.rollback()
        return {
            "success" : False,
            "error" : str(error)
        }

    finally :
        db.close()


def save_or_update_memory(memory_key , memory_value , memory_type , source = None):


    db = SessionLocal()

    try:

        memory = (
            db.query(UserMemory).
            filter(UserMemory.memory_key == memory_key)
            .first()
        )

        if memory is None :

            memory = UserMemory(
                memory_key = memory_key,
                memory_value = str(memory_value),
                memory_type = memory_type,
                source = source
            )

            db.add(memory)

            action = "created"

        else:

            memory.memory_value = str(memory_value)
            memory.memory_type = memory_type
            memory.source = source

            action = "updated"

        db.commit()
        db.refresh(memory)

        return {
            "success": True,
            "action": action,
            "memory_key": memory.memory_key,
            "memory_value": memory.memory_value
        }

    except Exception as error:

        db.rollback()

        return {
            "success": False,
            "error": str(error)
        }

    finally:

        db.close()
