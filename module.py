"""Coffee Explorer: A Personal Coffee Journal and Recommender Tool"""

# used to save and load the coffee log to a file so data persists between sessions
import json  
# used to create bar chart visualizations of coffee ratings
import matplotlib.pyplot as plt  

class CoffeeLog: 
    # runs automatically when the new CoffeeLog is created
    def __init__(self): 
        # empty list that will hold all coffee entries as dictionaries
        self.log = []  

    def add_coffee(self, name, roast, rating):
        """
        Adds a new coffee entry to the log.

        Parameters
        ----------
        name : str
            Name of the coffee.
        roast : str
            Roast level of the coffee (light, medium, dark).
        rating : int
            Rating of the coffee from 1 to 5.
        """
        # create a dictionary to store one coffee entry
        entry = {"name": name, "roast": roast, "rating": rating} 
        # add entry to end of the log list
        self.log.append(entry) 
        

    def get_top_rated(self):
        """
        Returns all coffee entries with the highest rating.

        Returns
        -------
        list
            A list of dictionaries representing the top rated coffees.
        """
        
        # starting value to compare ratings against    
        top_rating = 0 
        # loop through every coffee entry in the log
        for entry in self.log:  
            # if current entry is highest so far
            if entry["rating"] > top_rating:  
                # update to what the current entry rating is
                top_rating = entry["rating"]  
                
        # stores best coffee ratings in a list        
        best_coffee = [] 
        # loop through highest coffee ratings
        for entry in self.log:
            # checks if current entries matches the highest
            if entry["rating"] == top_rating:
                # if entries match add to best_coffee
                best_coffee.append(entry) 
        return best_coffee

    def recommend(self, roast):
        """
        Recommends coffees based on roast preference.

        Parameters
        ----------
        roast : str 
            The roast level to filter by (light, medium, dark)

        Returns
        -------
        list
            A list of dictionaries matching the requested roast.
        """

        # empty list to store matching coffees
        recommendations = []
        # loop through every entry in log
        for entry in self.log:
            # check if entry's roast matches requested roast
            if entry["roast"] == roast:
                # add matching entry to recommendations
                recommendations.append(entry)
        # return all matching coffees
        return recommendations

    def summarize(self):
        """
        Summarizes how many coffees are in the log and it's characteristics.
        
        Notes
        -----
        Prints to console, does not return a value.
        """

        # print total number of coffees in the log
        print (f"You have tried {len(self.log)} coffees!")
        # loop through and print each entry's details
        for entry in self.log:
            print(f"Name: {entry['name']}, Roast: {entry['roast']}, Rating: {entry['rating']}")

    def save_to_file(self, filename):
        """
        Saves the coffee log to a JSON file.

        Parameters
        ----------
        filename : str
            The name of the file to save the log to.
        """
        # open file in write mode
        with open(filename, "w") as f:
            # convert log to JSON and write to file
            json.dump(self.log, f)

    def load_from_file(self, filename):
        """
        Loads the coffee log from a JSON file.

        Parameters
        ----------
        filename : str
            The name of the file to load the log from.
        """
        # open file in read mode
        with open(filename, 'r') as f:
            # read JSON file and store as self.log
            self.log = json.load(f)
            
    def plot_ratings(self):
        """
        Plots a bar chart of coffee ratings.
    
        Notes
        -----
        Displays a matplotlib bar chart, does not return a value.
        """
        # get coffee names and ratings from the log
        names = [entry['name'] for entry in self.log]
        ratings = [entry['rating'] for entry in self.log]
        # create bar chart
        plt.bar(names, ratings)
        # label the chart
        plt.title('Coffee Ratings')
        plt.xlabel('Coffee')
        plt.ylabel('Rating')
        # display the chart
        plt.show() 