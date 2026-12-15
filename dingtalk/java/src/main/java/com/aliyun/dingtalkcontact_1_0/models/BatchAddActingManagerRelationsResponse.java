// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchAddActingManagerRelationsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchAddActingManagerRelationsResponseBody body;

    public static BatchAddActingManagerRelationsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchAddActingManagerRelationsResponse self = new BatchAddActingManagerRelationsResponse();
        return TeaModel.build(map, self);
    }

    public BatchAddActingManagerRelationsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchAddActingManagerRelationsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchAddActingManagerRelationsResponse setBody(BatchAddActingManagerRelationsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchAddActingManagerRelationsResponseBody getBody() {
        return this.body;
    }

}
