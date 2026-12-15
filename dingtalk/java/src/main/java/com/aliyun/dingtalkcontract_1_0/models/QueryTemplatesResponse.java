// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontract_1_0.models;

import com.aliyun.tea.*;

public class QueryTemplatesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryTemplatesResponseBody body;

    public static QueryTemplatesResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryTemplatesResponse self = new QueryTemplatesResponse();
        return TeaModel.build(map, self);
    }

    public QueryTemplatesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryTemplatesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryTemplatesResponse setBody(QueryTemplatesResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryTemplatesResponseBody getBody() {
        return this.body;
    }

}
