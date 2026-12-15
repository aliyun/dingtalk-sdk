// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchGetActingManagerRelationsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchGetActingManagerRelationsResponseBody body;

    public static BatchGetActingManagerRelationsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchGetActingManagerRelationsResponse self = new BatchGetActingManagerRelationsResponse();
        return TeaModel.build(map, self);
    }

    public BatchGetActingManagerRelationsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchGetActingManagerRelationsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchGetActingManagerRelationsResponse setBody(BatchGetActingManagerRelationsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchGetActingManagerRelationsResponseBody getBody() {
        return this.body;
    }

}
