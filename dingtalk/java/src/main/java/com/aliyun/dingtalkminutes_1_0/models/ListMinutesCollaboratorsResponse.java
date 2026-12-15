// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class ListMinutesCollaboratorsResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public ListMinutesCollaboratorsResponseBody body;

    public static ListMinutesCollaboratorsResponse build(java.util.Map<String, ?> map) throws Exception {
        ListMinutesCollaboratorsResponse self = new ListMinutesCollaboratorsResponse();
        return TeaModel.build(map, self);
    }

    public ListMinutesCollaboratorsResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public ListMinutesCollaboratorsResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public ListMinutesCollaboratorsResponse setBody(ListMinutesCollaboratorsResponseBody body) {
        this.body = body;
        return this;
    }
    public ListMinutesCollaboratorsResponseBody getBody() {
        return this.body;
    }

}
