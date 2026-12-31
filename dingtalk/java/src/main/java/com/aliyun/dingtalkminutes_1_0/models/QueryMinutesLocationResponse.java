// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class QueryMinutesLocationResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryMinutesLocationResponseBody body;

    public static QueryMinutesLocationResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryMinutesLocationResponse self = new QueryMinutesLocationResponse();
        return TeaModel.build(map, self);
    }

    public QueryMinutesLocationResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryMinutesLocationResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryMinutesLocationResponse setBody(QueryMinutesLocationResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryMinutesLocationResponseBody getBody() {
        return this.body;
    }

}
