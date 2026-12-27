---
title: "38.4. Un exemple complet de trigger sur événement"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Un exemple complet de trigger sur événement</span><div class="supported-versions">Supported Versions: <a href="../18/event-trigger-example.html">18</a> / <strong>17</strong> / <a href="../16/event-trigger-example.html">16</a> / <a href="../15/event-trigger-example.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-trigger-interface.html" title="38.3. Écrire des fonctions trigger sur événement en C">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 38. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-table-rewrite-example.html" title="38.5. Un exemple de trigger sur événement de table modifiée">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.3. Écrire des fonctions trigger sur événement en C </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.5. Un exemple de trigger sur événement de table modifiée</td></tr></table></div></div>

## 38\.4\. Un exemple complet de trigger sur événement { id="EVENT-TRIGGER-EXAMPLE" }

<div class="pgContent"><p>
   Voici un exemple très simple d'une fonction trigger sur événement écrite en
   C. (Les exemples de triggers écrits en langage procédural peuvent être trouvés
   dans la documentation de ces langages procédurals.)
  </p><p>
   La fonction <code class="function">noddl</code> lève une exception à chaque fois
   qu'elle est appelée. La définition du trigger événement associe la fonction
   à l'événement <code class="literal">ddl_command_start</code>. L'effet est qu'aucune
   commande DDL (à l'exception de celles mentionnées dans <a class="xref" href="event-trigger-definition.html" title="38.1. Aperçu du fonctionnement des triggers sur événement">Section 38.1</a>) ne peut être exécutée.
  </p><p>
   Voici le code source de la fonction trigger :
   </p><pre class="programlisting">
#include "postgres.h"

#include "commands/event_trigger.h"
#include "fmgr.h"


PG_MODULE_MAGIC;

Datum noddl(PG_FUNCTION_ARGS);

PG_FUNCTION_INFO_V1(noddl);

Datum
noddl(PG_FUNCTION_ARGS)
{
    EventTriggerData *trigdata;

    if (!CALLED_AS_EVENT_TRIGGER(fcinfo))  /* internal error */
        elog(ERROR, "not fired by event trigger manager");

    trigdata = (EventTriggerData *) fcinfo-&gt;context;

    (errcode(ERRCODE_INSUFFICIENT_PRIVILEGE),
     errmsg("command \"%s\" denied",
            GetCommandTagName(trigdata-&gt;tag))));

    PG_RETURN_NULL();
}
</pre><p>
   </p><p>
    Après avoir compilé le code source (voir <a class="xref" href="xfunc-c.html#DFUNC" title="36.10.5. Compiler et lier des fonctions chargées dynamiquement">Section 36.10.5</a>),
    déclarez la fonction et les triggers :
</p><pre class="programlisting">
CREATE FUNCTION noddl() RETURNS event_trigger
    AS 'noddl' LANGUAGE C;

CREATE EVENT TRIGGER noddl ON ddl_command_start
    EXECUTE FUNCTION noddl();
   </pre><p>
  </p><p>
   Maintenant vous pouvez tester le bon fonctionnement du trigger :
   </p><pre class="screen">
=# \dy
                     List of event triggers
 Name  |       Event       | Owner | Enabled | Function | Tags
-------+-------------------+-------+---------+----------+------
 noddl | ddl_command_start | dim   | enabled | noddl    |
(1 row)

=# CREATE TABLE foo(id serial);
ERROR:  command "CREATE TABLE" denied
   </pre><p>
  </p><p>
   Dans ce cas, pour pouvoir activier l'exécution de certaines commandes DDL,
   vous pouvez soit supprimer le trigger sur événement soit le désactiver. Il
   est généralement plus simple de désactiver le trigger pendant la durée de
   la transaction :
   </p><pre class="programlisting">
BEGIN;
ALTER EVENT TRIGGER noddl DISABLE;
CREATE TABLE foo (id serial);
ALTER EVENT TRIGGER noddl ENABLE;
COMMIT;
   </pre><p>
   (Pour rappel, les commandes DDL sur les triggers sur événement ne sont pas
   affectées par les triggers sur événement.)
  </p></div>
