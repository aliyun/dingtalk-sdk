// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkbizfinance_2_0.models;

import com.aliyun.tea.*;

public class QueryCollectionClaimTradesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public QueryCollectionClaimTradesResponseBody body;

    public static QueryCollectionClaimTradesResponse build(java.util.Map<String, ?> map) throws Exception {
        QueryCollectionClaimTradesResponse self = new QueryCollectionClaimTradesResponse();
        return TeaModel.build(map, self);
    }

    public QueryCollectionClaimTradesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public QueryCollectionClaimTradesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public QueryCollectionClaimTradesResponse setBody(QueryCollectionClaimTradesResponseBody body) {
        this.body = body;
        return this;
    }
    public QueryCollectionClaimTradesResponseBody getBody() {
        return this.body;
    }

}
