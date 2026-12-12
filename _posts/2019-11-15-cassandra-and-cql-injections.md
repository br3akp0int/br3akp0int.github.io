---
title: "CASSANDRA AND CQL INJECTIONS"
date: 2019-11-15
categories:
  - Security
tags:
  - nosql-injection
  - application-security
  - cassandra
  - prepared-statements
  - cql-injection
  - sql-injection
  - parameterization
  - query-builder
  - cql
  - owasp-top-ten
---

Cassandra DB has been there for a while now and is a purely NoSQL datastore. Although there are a number of other databases, its specialty lies in the fact that it is performant, reliable with no single point of failure (primarily due to master less clusters). From the time it was developed at Facebook, it has come a long way in terms of features offered (3.0 at the time of writing) and client driver support. It is an Apache project, now being used by Apple, Netflix, Uber, Easou as a heavy duty datastore.

You will find more and more systems storing and retrieving information using Cassandra nowadays. And it is very likely that you may come across a CassaDB when assessing a newer tech-stack. So how likely is an (SQL) or in this context a CQL injection given a target application uses Cassandra DB.

## The Cassandra Query Language:

Cassandra uses the Cassandra Query Language (CQL). This is not the same as our traditional SQL. It is an abstracted language and uses native syntax for a bunch of common operations. Nonetheless uses similar keywords such as Select, Create, Insert, etc. to CRUD on key spaces.

Data is stored as key value pairs that form part of objects. So, when data is retrieved it is in terms of json objects or a blob instead of subsequent items from a row. Now, talking of SQL injection, NoSQL Injection is clearly a thing then why the question for CQL injection? Because, many modern tech stack elements and frameworks come with built in features and secure methods. Hence, does Cassandra provide and use that by default is the question.

## Query Parameterization in CQL:

Ok so let’s address the elephant in the room. It turns out CASSANDRA-2475 introduced the feature of prepared statements and added it as a new feature for version 1.1.0. Prior to this you could not fire parameterized queries in Cassandra.

Below is the method it uses to ‘prepare’ a CQL query when we use parameterization in our code:

```text
CqlPreparedResult prepare_cql_query(1:required binary query, 2:required Compression compression)
+   throws (1:InvalidRequestException ire)

Executes a prepared CQL

CqlResult execute_prepared_cql_query(1:required i32 itemId, 2:required list<CqlBindValue> values)
+   throws (1:InvalidRequestException ire,
+           2:UnavailableException ue,
+           3:TimedOutException te,
+           4:SchemaDisagreementException sde)
```

. . .

To break a long story short, there is parameterization in Cassandra, however queries needs to be explicitly parameterized for that to do any kind of magic.

Note: To get the details of the patch, refer to the Appendix section below.

Meanwhile let’s hop to the attack side.

## CQL Injections:

Cassandra is a NoSQL datastore, hence it might be a good idea to craft your payloads accordingly. Although, if you are ever trying to drop column families though, be aware that multiple copies of a data point could be stored at various instances, and hence that may be a long shot. Injections in CQL, is an area of ongoing research however, the below can be used as starting points of attack. You can refine your payloads based on the application response to these. Below are few examples for inputs to a login interface:

*Craft Inputs Using Delimiters*

```text
username: admin' ALLOW FILTERING;
password: ANY
```

*Craft Inputs Using Comments >*

```text
username: admin'/*
password: */and pass>'
```

A login input such as above combines to form the final CQL query such as: -

```
#sql
SELECT * FROM users WHERE user = 'admin'/*' AND pass = '*/and pass>'' ALLOW FILTERING;
```

*Try Logical Operators in combination with input values such as:*

```text
&gt : “”    // remains true
{ &ne :  “”  }
```

Or something such as below when adding ‘key-value’ pairs in the request parameters meant to be passed to CQL:

```text
‘var’: {‘&gt’: ‘’}
Var[%24ne]=
```

## Myth of the Query Builder

The security teams have for long been after the life of developers criticizing their methods of writing queries. For most part this has been attributed to the insecure ways of writing SQL queries to fetch details from the database. Well, chide no more. Ironically, for most cases now, you could find that developers are not writing queries at all, instead they are passing it on to the ‘Query Builder’.

So, the question is, does the Query Builder (in this case the one for Cassandra) create the final queries as ‘prepared statements’ (by default)?

Look at the vanilla query written using both the methods:

*Base query:*

```
#sql
SELECT * FROM users WHERE uname=alice
```

*Using Query Builder:*

```
#java
session.exectute(QueryBuilder.select()
                                 .all()
                                 .from("users")
                                 .where(QueryBuilder.eq('uname', alice))
```

*Using Prepared Statement:*

```
#java
PreparedStatement ps = session.prepare("SELECT * FROM users WHERE uname=?");
session.execute(ps.bind(‘alice’);
```

**Query Parameterization in CQL** (*Correct Usage with Query Builder):*

Figure below shows the sequence of actions when a query is prepared. Cassandra parses the query string and returns a unique identifier as a reference.

![Prepared statement sequence](/assets/images/cassandra-and-cql-injections/cassandra.png){: .img-shadow}

Hence, we could use the below method to use prepare statements in our CQL queries:

```
#java
BuiltStatement bs = QueryBuilder.select().from("user1", "attr1")
       .where(eq("id", bindMarker()));
PreparedStatement preparedStatement = session.prepare(bs);
ResultSet result = session.execute(preparedStatement.bind(1));
```

## CONCLUSION

So, coming back to the crux of the discussion, what would you say if a developer/system is using Query Builders in Cassandra(which is often the case by default)? Is Cassandra then vulnerable to injections?

Well yes, it is. However, there are some considerations here.

**Exposure**: Although, applications around the world have started using it considerably, in most cases, it is not directly exposed beyond the network boundaries. Given the combination and likelihood of other datastores that may be in the network, a pen tester needs to identify that they are talking to a Cassandra DB. Also look for the business you are testing. For example, Cassandra being a NoSQL Database, would not be behind a transactional/Finance API interface.

**Non-Relational + NoSQL:** Cassandra is a non-relational datastore and comes with its own sets of benefits. As would be expected, it is best to go with NoSQL injections catering to CQL in particular. The payloads should cater to the key-value pair structure in the request, like schema of the CQL. Although, use of logical operators to carry out the injections might be a good start, you will need some creative tweaking of the vectors to pull off the CQL injections with considerable effect. As of this time, there seems to be very less documentation available for this.

**Query Structure:** It is safe assume that often times, the developer would have used the default Query Builder to create (or CRUD) respective key spaces in Cassandra. However, that does not mean that the query fired is a ‘prepared’ one. Hence, the right kind of attack payload should be equally effective even if query Builder has been used.

The later versions of Cassandra offer easy and explicit ways to create prepared statements for the developers. It is highly recommended to enable/use the same whenever using the Cassandra DB as your datastore.

*Note: This is an ongoing research and hence more to come. Please reach out or share if you have any thoughts around this.*

## Appendix:

**CASSANDRA-2475 to Enable Query Parameterization in CQL:**

CASSANDRA-2475 introduced the feature of prepared statements and added it as a new feature for version 1.1.0. Prior to this you could not fire parameterized queries in Cassandra.

Below is the method it uses to `prepare` a CQl query when we use parameterization:

```text
CqlPreparedResult prepare_cql_query(1:required binary query, 2:required Compression compression)

+   throws (1:InvalidRequestException ire)

Executes a prepared CQL

CqlResult execute_prepared_cql_query(1:required i32 itemId, 2:required list<CqlBindValue> values)
+   throws (1:InvalidRequestException ire,
+           2:UnavailableException ue,
+           3:TimedOutException te,
+           4:SchemaDisagreementException sde)
```

To process a prepared statement, CQl implements functions like process_prepared and hence the prepared statement patch that was rolled out for CASSANDRA-2475, looks something like:

```
#java
public static CqlResult process_prepared(CQLStatement statement, ClientState clientState, List<CqlBindValue> variables)
+   throws UnavailableException, InvalidRequestException, TimedOutException, SchemaDisagreementException
+   {
+       if (logger.isDebugEnabled()) logger.debug("CQL QUERY: {}", statement.cql);

+       // Check to see if there are any bound variables to verify
+       if (!(variables.isEmpty() && (statement.boundTerms==0)))
+       {
+           if (variables.size() != statement.boundTerms)
+               throw new InvalidRequestException(String.format("there were %d markers(?) in CQL but  %d bound variables",
+                   statement.boundTerms, variables.size()) + "\n" + statement.cql);

+           // at this point there is a match in count between markers and variables that is non-zero

+           if (logger.isTraceEnabled()) for (int i = 0; i < variables.size(); i++)
+               logger.trace(displayCqlBindValue(variables.get(i), i + 1));
+       }

+       CqlResult result = doTheStatement(statement, clientState, variables);

+       return result;
+   }
```

And finally, to get a CqlPreparedResult it prepares a CQL query by passing the base query string and compression type. I removed the frills for some ease here:

```
#java
try
+       {
+           CQLStatement statement = QueryProcessor.prepare(queryString, state());

+           // discover all the marked Terms and hang them off of statement for use later
+           QueryProcessor.discoverMarkedTerms(statement);
+           if (logger.isTraceEnabled()) logger.trace("Discovered "+ statement.boundTerms + " bound variables.");

+           // put the prepared Statement into the Map
+           state.getPrepared().put(itemId, statement);
+           if (logger.isTraceEnabled()) logger.trace("Storing prepared statement: #"+ itemId + " count:"+state.getPrepared().size());
+           CqlStatementType statementType = CqlStatementType.findByValue(statement.type.ordinal());
+           return new CqlPreparedResult(statementType, itemId, statement.boundTerms);
+       }
```
