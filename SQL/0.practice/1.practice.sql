DROP TABLE IF EXISTS Queries;

CREATE TABLE Queries (query_name TEXT, result TEXT, position INT, rating INT);
INSERT INTO Queries VALUES
 ('Dog', 'Golden Retriever', 1,   5),
 ('Dog', 'German Shepherd',  2,   5),
 ('Dog', 'Mule',             200, 1),
 ('Cat', 'Shirazi',          5,   2),
 ('Cat', 'Siamese',          3,   3),
 ('Cat', 'Sphynx',           7,   4);

select query_name,

CASE WHEN round(AVG(rating*1.0 / position),2) as quality
case when sum(round(1.0/count(*)*100),2 )as poor_query_percentage

from Queries
group by query_name