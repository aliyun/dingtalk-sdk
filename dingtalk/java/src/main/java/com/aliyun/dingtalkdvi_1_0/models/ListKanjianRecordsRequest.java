// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class ListKanjianRecordsRequest extends TeaModel {
    /**
     * <strong>example:</strong>
     * <p>aWQ6MTAw</p>
     */
    @NameInMap("cursor")
    public String cursor;

    /**
     * <strong>example:</strong>
     * <p>BV0000000001</p>
     */
    @NameInMap("deviceSn")
    public String deviceSn;

    /**
     * <strong>example:</strong>
     * <p>1760086400000</p>
     */
    @NameInMap("endTime")
    public Long endTime;

    /**
     * <strong>example:</strong>
     * <p>task0001</p>
     */
    @NameInMap("mainTaskId")
    public String mainTaskId;

    @NameInMap("operatorUserId")
    public String operatorUserId;

    /**
     * <strong>example:</strong>
     * <p>10</p>
     */
    @NameInMap("pageSize")
    public Long pageSize;

    /**
     * <strong>example:</strong>
     * <p>dingtalk_bv</p>
     */
    @NameInMap("source")
    public String source;

    /**
     * <strong>example:</strong>
     * <p>1760000000000</p>
     */
    @NameInMap("startTime")
    public Long startTime;

    public static ListKanjianRecordsRequest build(java.util.Map<String, ?> map) throws Exception {
        ListKanjianRecordsRequest self = new ListKanjianRecordsRequest();
        return TeaModel.build(map, self);
    }

    public ListKanjianRecordsRequest setCursor(String cursor) {
        this.cursor = cursor;
        return this;
    }
    public String getCursor() {
        return this.cursor;
    }

    public ListKanjianRecordsRequest setDeviceSn(String deviceSn) {
        this.deviceSn = deviceSn;
        return this;
    }
    public String getDeviceSn() {
        return this.deviceSn;
    }

    public ListKanjianRecordsRequest setEndTime(Long endTime) {
        this.endTime = endTime;
        return this;
    }
    public Long getEndTime() {
        return this.endTime;
    }

    public ListKanjianRecordsRequest setMainTaskId(String mainTaskId) {
        this.mainTaskId = mainTaskId;
        return this;
    }
    public String getMainTaskId() {
        return this.mainTaskId;
    }

    public ListKanjianRecordsRequest setOperatorUserId(String operatorUserId) {
        this.operatorUserId = operatorUserId;
        return this;
    }
    public String getOperatorUserId() {
        return this.operatorUserId;
    }

    public ListKanjianRecordsRequest setPageSize(Long pageSize) {
        this.pageSize = pageSize;
        return this;
    }
    public Long getPageSize() {
        return this.pageSize;
    }

    public ListKanjianRecordsRequest setSource(String source) {
        this.source = source;
        return this;
    }
    public String getSource() {
        return this.source;
    }

    public ListKanjianRecordsRequest setStartTime(Long startTime) {
        this.startTime = startTime;
        return this;
    }
    public Long getStartTime() {
        return this.startTime;
    }

}
