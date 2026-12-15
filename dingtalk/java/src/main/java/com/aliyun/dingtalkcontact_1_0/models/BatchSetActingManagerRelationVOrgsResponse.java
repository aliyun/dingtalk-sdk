// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class BatchSetActingManagerRelationVOrgsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public BatchSetActingManagerRelationVOrgsResponseBody body;

    public static BatchSetActingManagerRelationVOrgsResponse build(java.util.Map<String, ?> map) throws Exception {
        BatchSetActingManagerRelationVOrgsResponse self = new BatchSetActingManagerRelationVOrgsResponse();
        return TeaModel.build(map, self);
    }

    public BatchSetActingManagerRelationVOrgsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public BatchSetActingManagerRelationVOrgsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public BatchSetActingManagerRelationVOrgsResponse setBody(BatchSetActingManagerRelationVOrgsResponseBody body) {
        this.body = body;
        return this;
    }
    public BatchSetActingManagerRelationVOrgsResponseBody getBody() {
        return this.body;
    }

}
