%% Lesson 0004: starts one chat_conn process per connection.
-module(chat_conn_sup).
-behaviour(supervisor).
-export([start_link/0, start_conn/1]).
-export([init/1]).

start_link() ->
    supervisor:start_link({local, ?MODULE}, ?MODULE, []).

start_conn(Socket) ->
    supervisor:start_child(?MODULE, [Socket]).

%% temporary: a dead connection is never restarted. Its socket has gone,
%% so there is nothing to restart it with. The client reconnects instead.
init([]) ->
    Flags = #{strategy => simple_one_for_one},
    Conn = #{id => conn,
             start => {chat_conn, start_link, []},
             restart => temporary},
    {ok, {Flags, [Conn]}}.
