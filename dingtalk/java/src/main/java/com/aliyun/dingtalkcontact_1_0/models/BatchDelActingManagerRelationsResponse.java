// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchDelActingManagerRelationsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchDelActingManagerRelationsResponseBody body;

    public static BatchDelActingManagerRelationsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchDelActingManagerRelationsResponse self = new BatchDelActingManagerRelationsResponse();
        return TeaModel.build(map, self);
    }

    public BatchDelActingManagerRelationsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchDelActingManagerRelationsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchDelActingManagerRelationsResponse setBody(BatchDelActingManagerRelationsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchDelActingManagerRelationsResponseBody getBody() {
        return this.body;
    }

}
