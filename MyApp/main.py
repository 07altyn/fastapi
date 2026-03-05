from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.params import Depends
from sqlalchemy.orm import Session
from starlette import status

from MyApp import models
from MyApp.database import get_db, engine
from MyApp.models import FootballPlayer
from MyApp.schema import Player
from . import schema

app = FastAPI()

models.Base.metadata.create_all(bind=engine)


# creating a method to get the players
@app.get("/player", status_code=status.HTTP_200_OK, response_model=List[Player])
async def get_player(db: Session = Depends(get_db)):
    player = db.query(FootballPlayer).all()
    return player


@app.post("/player",
          status_code=status.HTTP_201_CREATED,
          response_model=Player)
async def create_player(player: schema.Player, db: Session = Depends(get_db)):
    new_player = models.FootballPlayer(
        **player.model_dump()
    )
    db.add(new_player)
    db.commit()
    db.refresh(new_player)
    return new_player


@app.delete("/player/{player_id}",
            status_code=status.HTTP_204_NO_CONTENT)
async def delete_player(player_id: int, db: Session = Depends(get_db)):
    player = db.query(FootballPlayer).filter(models.FootballPlayer.id == player_id)

    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Please check again")

    player.delete(synchronize_session=False)
    db.commit()


@app.put("/player/{player_id}",
         status_code=status.HTTP_202_ACCEPTED,
         response_model=List[Player])
async def update_player(player_id: int, update_params: schema.Player, db: Session = Depends(get_db)):
    player_query = db.query(FootballPlayer).filter(models.FootballPlayer.id == player_id)
    player = player_query.first()

    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Please check again")

    player_query.update(update_params.model_dump(), synchronize_session=False)
    db.commit()

    updated_player = player_query.first()
    return [updated_player]


@app.put("/player/{player_id}",
         status_code=status.HTTP_202_ACCEPTED,
         response_model=List[Player])
async def update_player(player_id: int, update_params: schema.Player, db: Session = Depends(get_db)):
    player_query = db.query(FootballPlayer).filter(models.FootballPlayer.id == player_id)
    player = player_query.first()

    if player is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Please check again")

    player_query.update(update_params.model_dump(), synchronize_session=False)
    db.commit()

    updated_player = player_query.first()
    return [updated_player]
