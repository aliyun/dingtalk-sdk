// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetRightBookSumDataResponseBody extends TeaModel {
    @NameInMap("averageConcurrentUsed")
    public Integer averageConcurrentUsed;

    @NameInMap("averageCount")
    public String averageCount;

    @NameInMap("averageDuration")
    public String averageDuration;

    @NameInMap("averageMeetingDuration")
    public Integer averageMeetingDuration;

    @NameInMap("averagePerson")
    public String averagePerson;

    @NameInMap("maxConcurrentUsed")
    public Integer maxConcurrentUsed;

    @NameInMap("sumConcurrentUsed")
    public Integer sumConcurrentUsed;

    @NameInMap("totalCount")
    public Integer totalCount;

    @NameInMap("totalDuration")
    public Integer totalDuration;

    @NameInMap("totalMeetingDuration")
    public Integer totalMeetingDuration;

    @NameInMap("totalPerson")
    public Integer totalPerson;

    public static GetRightBookSumDataResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetRightBookSumDataResponseBody self = new GetRightBookSumDataResponseBody();
        return TeaModel.build(map, self);
    }

    public GetRightBookSumDataResponseBody setAverageConcurrentUsed(Integer averageConcurrentUsed) {
        this.averageConcurrentUsed = averageConcurrentUsed;
        return this;
    }
    public Integer getAverageConcurrentUsed() {
        return this.averageConcurrentUsed;
    }

    public GetRightBookSumDataResponseBody setAverageCount(String averageCount) {
        this.averageCount = averageCount;
        return this;
    }
    public String getAverageCount() {
        return this.averageCount;
    }

    public GetRightBookSumDataResponseBody setAverageDuration(String averageDuration) {
        this.averageDuration = averageDuration;
        return this;
    }
    public String getAverageDuration() {
        return this.averageDuration;
    }

    public GetRightBookSumDataResponseBody setAverageMeetingDuration(Integer averageMeetingDuration) {
        this.averageMeetingDuration = averageMeetingDuration;
        return this;
    }
    public Integer getAverageMeetingDuration() {
        return this.averageMeetingDuration;
    }

    public GetRightBookSumDataResponseBody setAveragePerson(String averagePerson) {
        this.averagePerson = averagePerson;
        return this;
    }
    public String getAveragePerson() {
        return this.averagePerson;
    }

    public GetRightBookSumDataResponseBody setMaxConcurrentUsed(Integer maxConcurrentUsed) {
        this.maxConcurrentUsed = maxConcurrentUsed;
        return this;
    }
    public Integer getMaxConcurrentUsed() {
        return this.maxConcurrentUsed;
    }

    public GetRightBookSumDataResponseBody setSumConcurrentUsed(Integer sumConcurrentUsed) {
        this.sumConcurrentUsed = sumConcurrentUsed;
        return this;
    }
    public Integer getSumConcurrentUsed() {
        return this.sumConcurrentUsed;
    }

    public GetRightBookSumDataResponseBody setTotalCount(Integer totalCount) {
        this.totalCount = totalCount;
        return this;
    }
    public Integer getTotalCount() {
        return this.totalCount;
    }

    public GetRightBookSumDataResponseBody setTotalDuration(Integer totalDuration) {
        this.totalDuration = totalDuration;
        return this;
    }
    public Integer getTotalDuration() {
        return this.totalDuration;
    }

    public GetRightBookSumDataResponseBody setTotalMeetingDuration(Integer totalMeetingDuration) {
        this.totalMeetingDuration = totalMeetingDuration;
        return this;
    }
    public Integer getTotalMeetingDuration() {
        return this.totalMeetingDuration;
    }

    public GetRightBookSumDataResponseBody setTotalPerson(Integer totalPerson) {
        this.totalPerson = totalPerson;
        return this;
    }
    public Integer getTotalPerson() {
        return this.totalPerson;
    }

}
