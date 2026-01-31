I finally got to add filtering which the user can use to search for their name and transactions.

This is done with the use of the function {ilike} as used below:
        query = query.filter(transction.whatever_column_of_interest.ilike(f"%{search_variable)%"))

If you were wondering how I got the data used. I asked for the code to be written by AI and I ran it. I looked at the table name and  columns using an Sql database viewer and recreated the structure of the model from it. It would  have been unrealistic to use inpersistent data as I want something that looks like a real production environment.
